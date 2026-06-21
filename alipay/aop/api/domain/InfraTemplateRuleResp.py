#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InfraTemplateRuleResp(AlipayModel):
    check_rule: Optional[str] = None
    desc: Optional[str] = None
    height: Optional[str] = None
    max_size: Optional[str] = None
    min_bitrate: Optional[str] = None
    min_play_time: Optional[str] = None
    min_size: Optional[str] = None
    width: Optional[str] = None
