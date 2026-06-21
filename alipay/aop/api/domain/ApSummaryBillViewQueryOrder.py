#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApSummaryBillViewQueryOrder(AlipayModel):
    arrangement_no: Optional[str] = None
    bill_end_month: Optional[str] = None
    bill_nos: Optional[str] = None
    bill_start_month: Optional[str] = None
    bill_status_list: Optional[str] = None
    biz_pd_code_list: Optional[str] = None
    business_dimension_1: Optional[str] = None
    business_dimension_2: Optional[str] = None
    business_dimension_3: Optional[str] = None
    business_dimension_4: Optional[str] = None
    business_dimension_5: Optional[str] = None
    business_dimension_6: Optional[str] = None
    business_dimension_7: Optional[str] = None
    ccy: Optional[str] = None
    inst_id_list: Optional[str] = None
    negative: Optional[str] = None
    sales_product_code_list: Optional[str] = None
    settle_ip_role_id: Optional[str] = None
    settle_merchant_id: Optional[str] = None
    settle_status_list: Optional[str] = None
    settle_time_type_list: Optional[str] = None
