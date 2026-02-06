# -*- coding: utf-8 -*-
name = "typescript"
version = "4.7.4"

authors = ["M83"]
description = "TypeScript compiler packaged with npm"
build_requires = []

build_command = "python {root}/rezbuild.py {install}"

def commands():
    env.PATH.prepend("{root}/bin")
    env.TYPESCRIPT_ROOT = "{root}"

