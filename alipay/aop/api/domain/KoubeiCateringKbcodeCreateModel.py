#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbCodeBindInfoVO import KbCodeBindInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringKbcodeCreateModel(AlipayModel):
    bind_info_list: Optional[List[KbCodeBindInfoVO]] = None
    request_id: Optional[str] = None
    stuff_template: Optional[str] = None
    stuff_type: Optional[str] = None
