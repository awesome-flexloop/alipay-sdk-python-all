#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ParticipantDTO import ParticipantDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundFlexiblestaffingAuthenticationApplyModel(AlipayModel):
    apply_link_type: Optional[str] = None
    back_url: Optional[str] = None
    back_url_type: Optional[str] = None
    biz_scene: Optional[str] = None
    channel: Optional[str] = None
    employee_card_no: Optional[str] = None
    expire_time: Optional[str] = None
    out_biz_no: Optional[str] = None
    principal_info: Optional[ParticipantDTO] = None
    product_code: Optional[str] = None
