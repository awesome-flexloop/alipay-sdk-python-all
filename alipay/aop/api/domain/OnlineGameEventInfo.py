#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OnlineGameEventInfo(AlipayModel):
    content: Optional[str] = None
    game_event_id: Optional[str] = None
    out_game_event_no: Optional[str] = None
    progress_unit: Optional[str] = None
    progress_value: Optional[str] = None
    status: Optional[str] = None
    title: Optional[str] = None
