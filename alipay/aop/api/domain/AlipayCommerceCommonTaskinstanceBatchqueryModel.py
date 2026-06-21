#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceCommonTaskinstanceBatchqueryModel(AlipayModel):
    hunter_id: Optional[str] = None
    hunter_open_id: Optional[str] = None
    merchant_pid: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    task_type: Optional[str] = None
