#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TinyGameRes(AlipayModel):
    tiny_game_id: Optional[str] = None
    tiny_game_name: Optional[str] = None
