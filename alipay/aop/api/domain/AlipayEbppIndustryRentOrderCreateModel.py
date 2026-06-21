#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RentPayBankInfo import RentPayBankInfo
from alipay.aop.api.domain.RentPayBillDetail import RentPayBillDetail
from alipay.aop.api.domain.RentPayContractInfo import RentPayContractInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryRentOrderCreateModel(AlipayModel):
    accfund_center_no: Optional[str] = None
    bill_detail: Optional[RentPayBillDetail] = None
    biz_time_out: Optional[str] = None
    cert_num: Optional[str] = None
    housing_name: Optional[str] = None
    housing_url: Optional[str] = None
    org_city: Optional[str] = None
    org_code: Optional[str] = None
    out_biz_no: Optional[str] = None
    redirect_url: Optional[str] = None
    rent_bank_info: Optional[RentPayBankInfo] = None
    rent_contract_info: Optional[RentPayContractInfo] = None
