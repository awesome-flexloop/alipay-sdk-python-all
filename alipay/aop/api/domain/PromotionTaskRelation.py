#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PromotionTaskRelation(AlipayModel):
    apply_reason: Optional[str] = None
    commodity_id: Optional[str] = None
    commodity_name: Optional[str] = None
    create_time: Optional[str] = None
    promoter_contact_name: Optional[str] = None
    promoter_contact_phone: Optional[str] = None
    promoter_name: Optional[str] = None
    promoter_pid: Optional[str] = None
    promotion_id: Optional[str] = None
    promotion_name: Optional[str] = None
