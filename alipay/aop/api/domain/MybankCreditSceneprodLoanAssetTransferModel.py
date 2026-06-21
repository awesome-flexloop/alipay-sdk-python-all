#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSceneprodLoanAssetTransferModel(AlipayModel):
    account_no: Optional[str] = None
    ext_param: Optional[str] = None
    finance_inst_iprole_id: Optional[str] = None
    org_code: Optional[str] = None
    out_order_no: Optional[str] = None
    product_code: Optional[str] = None
    service_inst_iprole_id: Optional[str] = None
    site: Optional[str] = None
    site_user_id: Optional[str] = None
