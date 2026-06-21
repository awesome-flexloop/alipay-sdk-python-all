#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ClaimReportSeltInfoModel(AlipayModel):
    acct_pay_amount: Optional[str] = None
    admission_date: Optional[str] = None
    cash_pay_amount: Optional[str] = None
    discharge_ate: Optional[str] = None
    hifp_pay_amout: Optional[str] = None
    inquery_id: Optional[str] = None
    med_type: Optional[str] = None
    medfee_sumamt: Optional[str] = None
    medical_org_id: Optional[str] = None
    medical_org_name: Optional[str] = None
    medins_type_name: Optional[str] = None
    othfund_pay_amount: Optional[str] = None
    self_pay_amount: Optional[str] = None
    selt_time: Optional[str] = None
    setl_id: Optional[str] = None
