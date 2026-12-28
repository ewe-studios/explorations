import { Tests } from "rive/test";
import { Player } from "./Player";
import { Vector } from "rive/vector";
export class Check extends Tests {
    override run(): void {
        test("fit and map through horizontal and vertical margins", (expect) => {
            let player = new Player();
            player.fit(800,600);
            expect.that(player.top).is(75);
            let p = player.localPoint(Vector.xy(400,300));
            expect.that(p.x).is(640);
            expect.that(p.y).is(360);
            player.fit(960,360);
            expect.that(player.left).is(160);
            let corner = player.localPoint(Vector.xy(800,360));
            expect.that(corner.x).is(1280);
            expect.that(corner.y).is(720);
        });
        test("local game embedded", (expect) => {
            let data = this.blob("game");
            expect.that(data != null).is(true);
            if (data != null) expect.that(data.byteLength).is(10031746);
        });
    }
}
