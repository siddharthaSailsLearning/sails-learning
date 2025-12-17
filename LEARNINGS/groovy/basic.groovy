#!/usr/bin/env groovy
println "Hello from shebang"

//Reserved Keywords
def "abstract"() { true }
assert this.abstract() // Qualified call

def as = true
assert as

def in() { false }
assert this.in()

def name
def item3
def with_underscore
def $dollarStart

def map = [:]
map."space in key" = "ALLOWED"
map.'dash-key' = "ALLOWED"
assert map."space in key" == "ALLOWED"