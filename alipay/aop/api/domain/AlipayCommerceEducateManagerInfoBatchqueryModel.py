#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateManagerInfoBatchqueryModel(AlipayModel):
    employee_no: Optional[str] = None
    inst_id: Optional[str] = None
    manager_type: Optional[str] = None
    name: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
