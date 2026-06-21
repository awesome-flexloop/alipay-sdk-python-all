#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcJointaccountbillDetailBatchqueryModel(AlipayModel):
    biz_scene: Optional[str] = None
    employee_id: Optional[str] = None
    end_date: Optional[str] = None
    enterprise_id: Optional[str] = None
    open_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    start_date: Optional[str] = None
    user_id: Optional[str] = None
