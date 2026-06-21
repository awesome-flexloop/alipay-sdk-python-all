#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EventBacktrackingVO import EventBacktrackingVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EvnetResultVO(AlipayModel):
    backtrackings: Optional[EventBacktrackingVO] = None
    create_time: Optional[str] = None
    event_code: Optional[str] = None
    event_id: Optional[str] = None
    remarks: Optional[str] = None
