#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MsgFatigueVO import MsgFatigueVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantMsgTemplateVO(AlipayModel):
    delivery_settings: Optional[str] = None
    fatigue: Optional[MsgFatigueVO] = None
    keyword_desc: Optional[str] = None
    name: Optional[str] = None
    scene_rule: Optional[str] = None
    status: Optional[str] = None
    template_id: Optional[str] = None
