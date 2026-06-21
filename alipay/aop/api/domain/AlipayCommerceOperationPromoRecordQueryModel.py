#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationPromoRecordQueryModel(AlipayModel):
    activity_code: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    query_data: Optional[str] = None
    subject_id: Optional[str] = None
    subject_type: Optional[str] = None
