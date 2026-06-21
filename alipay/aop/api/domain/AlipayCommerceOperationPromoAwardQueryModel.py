#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationPromoAwardQueryModel(AlipayModel):
    activity_code: Optional[str] = None
    end_time: Optional[str] = None
    start_time: Optional[str] = None
    subject_id: Optional[str] = None
    subject_type: Optional[str] = None
