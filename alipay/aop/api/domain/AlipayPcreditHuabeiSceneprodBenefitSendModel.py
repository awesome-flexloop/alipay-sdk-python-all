#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiSceneprodBenefitSendModel(AlipayModel):
    benefit_channel: Optional[str] = None
    benefit_id: Optional[str] = None
    benefit_type: Optional[str] = None
    biz_date: Optional[str] = None
    biz_scene: Optional[str] = None
    instance_id: Optional[str] = None
    memo: Optional[str] = None
    open_id: Optional[str] = None
    out_request_no: Optional[str] = None
    partner_id: Optional[str] = None
    request_from: Optional[str] = None
    security_content: Optional[str] = None
    user_id: Optional[str] = None
