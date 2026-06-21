#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Pair import Pair
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncArbillMonthstatementbillQueryModel(AlipayModel):
    anl_dmsn_1_list: Optional[str] = None
    anl_dmsn_2_list: Optional[str] = None
    anl_dmsn_3_list: Optional[str] = None
    anl_dmsn_4_list: Optional[str] = None
    arrangement_no: Optional[str] = None
    bill_month_begin: Optional[str] = None
    bill_month_end: Optional[str] = None
    charge_itme_code: Optional[str] = None
    check_state: Optional[str] = None
    dmsn_query_list: Optional[List[Pair]] = None
    env_source: Optional[str] = None
    inst_id: Optional[str] = None
    invoice_status: Optional[str] = None
    ip_id: Optional[str] = None
    ip_role_id: Optional[str] = None
    no_include_unify_settle: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    pay_status_list: Optional[str] = None
    pay_way_list: Optional[str] = None
    prod_code: Optional[str] = None
    settle_period: Optional[str] = None
    settle_type: Optional[str] = None
    type_list: Optional[str] = None
