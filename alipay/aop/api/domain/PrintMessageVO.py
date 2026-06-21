#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PrintMessageVO(AlipayModel):
    cmd_type: Optional[str] = None
    cmds: Optional[str] = None
