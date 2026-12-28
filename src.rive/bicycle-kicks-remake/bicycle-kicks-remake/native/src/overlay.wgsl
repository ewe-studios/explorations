struct Vertex {
    @builtin(position) pos:vec4f,
    @location(0) uv:vec2f,
    @location(1) color:vec4f,
}
@group(0) @binding(0) var picture:texture_2d<f32>;
@group(0) @binding(1) var filtering:sampler;
@vertex fn hud(@location(0) xy:vec2f,@location(1) uv:vec2f,@location(2) color:vec4f)->Vertex{
    return Vertex(vec4f(xy/vec2f(640.,-360.)+vec2f(-1.,1.),0.,1.),uv,color);
}
@fragment fn ink(in:Vertex)->@location(0) vec4f {
    return vec4f(in.color.rgb,in.color.a*textureSample(picture,filtering,in.uv).r);
}
@vertex fn screen(@builtin(vertex_index) i:u32)->Vertex {
    let uv=vec2f(f32((i<<1u)&2u),f32(i&2u));
    return Vertex(vec4f(uv*vec2f(2.,-2.)+vec2f(-1.,1.),0.,1.),uv,vec4f(1.));
}
@fragment fn show(in:Vertex)->@location(0) vec4f {
    return textureSample(picture,filtering,in.uv);
}
@fragment fn srgb(in:Vertex)->@location(0) vec4f {
    let c=textureSample(picture,filtering,in.uv).rgb;
    return vec4f(select(pow((c+0.055)/1.055,vec3f(2.4)),c/12.92,c<=vec3f(0.04045)),1.);
}
