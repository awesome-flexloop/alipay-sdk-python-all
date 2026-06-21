#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoMessageDetailsQueryModel(AlipayModel):
    biz_id: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    phone_number: Optional[str] = None
    send_date: Optional[str] = None
