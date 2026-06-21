#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AccessFailReasonVO import AccessFailReasonVO
from alipay.aop.api.domain.MsgFatigueVO import MsgFatigueVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantMsgTemplateLibVO(AlipayModel):
    code: Optional[str] = None
    delivery_settings: Optional[str] = None
    fatigue: Optional[MsgFatigueVO] = None
    has_push: Optional[str] = None
    industry_code: Optional[str] = None
    industry_scenario: Optional[str] = None
    keyword_desc: Optional[str] = None
    name: Optional[str] = None
    not_selectable_reason: Optional[AccessFailReasonVO] = None
    scene_rule: Optional[str] = None
    selectable: Optional[str] = None
    status: Optional[str] = None
