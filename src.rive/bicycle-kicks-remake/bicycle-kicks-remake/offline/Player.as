import { Node, Context } from "rive/host";
import { Renderer } from "rive/renderer";
import { Artboard, ArtboardView } from "rive/artboard";
import { Mat2D } from "rive/mat2d";
import { Vector } from "rive/vector";
import { Path } from "rive/path";
import { PointerEvent, ScrollEvent, KeyboardEvent, TextInput, GamepadEvent } from "rive/events";

export class Player extends Node {
    game: Artboard? = null;
    board: ArtboardView? = null;
    scale: f32 = 1;
    left: f32 = 0;
    top: f32 = 0;
    screen: Path = new Path();
    fit(w: f32, h: f32): void {
        this.scale = w / 1280 < h / 720 ? w / 1280 : h / 720;
        this.left = (w - 1280 * this.scale) * 0.5;
        this.top = (h - 720 * this.scale) * 0.5;
    }
    localPoint(p: Vector): Vector {
        return Vector.xy((p.x - this.left) / this.scale, (p.y - this.top) / this.scale);
    }
    mapPointer(e: PointerEvent): bool {
        if (this.scale <= 0) return false;
        e.position = this.localPoint(e.position);
        e.previousPosition = this.localPoint(e.previousPosition);
        e.movement = e.movement / this.scale;
        return true;
    }
    override init(context: Context): bool {
        this.board = context.artboard();
        this.screen.moveTo(Vector.xy(0,0));
        this.screen.lineTo(Vector.xy(1280,0));
        this.screen.lineTo(Vector.xy(1280,720));
        this.screen.lineTo(Vector.xy(0,720));
        this.screen.close();
        this.load(context);
        return true;
    }
    async load(context: Context): Promise<void> {
        let data = context.blob("game");
        if (data == null) {
            context.log("Missing local game");
            return;
        }
        let file = await context.decodeFile(data);
        context.log(file.artboardNames.join(", "));
        let game = file.artboard("Bicycle Kicks");
        file.release();
        if (game != null) {
            game.width = 1280;
            game.height = 720;
            this.game = game;
        }
    }
    override advance(seconds: f64): bool {
        let g = this.game;
        if (g != null) g.advance(seconds);
        return true;
    }
    override draw(r: Renderer): void {
        let g = this.game;
        let board = this.board;
        if (board != null) this.fit(<f32>board.width, <f32>board.height);
        if (g == null || this.scale <= 0) return;
        r.save();
        r.transform(Mat2D.values(this.scale, 0, 0, this.scale, this.left, this.top));
        r.clipPath(this.screen);
        g.draw(r);
        r.restore();
    }
    override keyboardEvent(e: KeyboardEvent): bool {
        let g = this.game;
        return g != null && g.keyboardEvent(e);
    }
    override textEvent(e: TextInput): bool {
        let g = this.game;
        return g != null && g.textEvent(e);
    }
    override pointerDown(e: PointerEvent): void {
        let g = this.game;
        if (!this.mapPointer(e)) return;
        if (e.position.x < 0 || e.position.x > 1280 || e.position.y < 0 || e.position.y > 720) return;
        if (g != null && g.pointerDown(e) != 0) e.hit();
    }
    override pointerMove(e: PointerEvent): void {
        let g = this.game;
        if (g != null && this.mapPointer(e) && g.pointerMove(e) != 0) e.hit();
    }
    override pointerUp(e: PointerEvent): void {
        let g = this.game;
        if (g != null && this.mapPointer(e) && g.pointerUp(e) != 0) e.hit();
    }
    override pointerExit(e: PointerEvent): void {
        let g = this.game;
        if (g != null && this.mapPointer(e)) g.pointerExit(e);
    }
    override pointerScroll(e: ScrollEvent): void {
        let g = this.game;
        if (this.scale <= 0) return;
        e.position = this.localPoint(e.position);
        e.delta = e.delta / this.scale;
        if (g != null && g.pointerScroll(e) != 0) e.hit();
    }
    override gamepadConnected(e: GamepadEvent): void {
        let g = this.game;
        if (g != null) g.gamepadConnected(e);
    }
    override gamepadEvent(e: GamepadEvent): bool {
        let g = this.game;
        return g != null && g.gamepadEvent(e) != 0;
    }
    override gamepadDisconnected(e: GamepadEvent): void {
        let g = this.game;
        if (g != null) g.gamepadDisconnected(e);
    }
    override dispose(): void {
        let g = this.game;
        if (g != null) g.release();
    }
}
