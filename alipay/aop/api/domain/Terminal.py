#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Terminal(AlipayModel):
    mac: Optional[str] = None
    os: Optional[str] = None
    os_arch: Optional[str] = None
    os_version: Optional[str] = None
    terminal_type: Optional[str] = None
    terminal_version: Optional[str] = None
