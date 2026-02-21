*** Settings ***
Documentation       Test library code

Library             rfplaywright


*** Test Cases ***
Test Library
    [Documentation]  Testing if library playwright wrapper works

    ${browser}    New Browser    FIREFOX
    ${ctx1}    New Context    ${browser}
    New Page    ${ctx1}    https://google.com
