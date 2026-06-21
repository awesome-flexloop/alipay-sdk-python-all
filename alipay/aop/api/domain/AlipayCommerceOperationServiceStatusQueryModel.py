#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationServiceStatusQueryModel(AlipayModel):
    request_data: Optional[str] = None
    service_code: Optional[str] = None
    subject_id: Optional[str] = None
    subject_type: Optional[str] = None
