#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InfoSecAnalyzeSyncContent(AlipayModel):
    business_id: Optional[str] = None
    check_labels: Optional[str] = None
    data: Optional[str] = None
    data_id: Optional[str] = None
    product_id: Optional[str] = None
    publish_time: Optional[str] = None
    request_id: Optional[str] = None
