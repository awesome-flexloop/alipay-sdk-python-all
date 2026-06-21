#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SceneExtParam import SceneExtParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSceneprodLoanApplyModel(AlipayModel):
    alipay_version: Optional[str] = None
    back_url: Optional[str] = None
    channel: Optional[str] = None
    ext_param: Optional[str] = None
    ext_param_info: Optional[SceneExtParam] = None
    finance_inst_iprole_id: Optional[str] = None
    loan_amt: Optional[str] = None
    loan_period: Optional[str] = None
    order_type: Optional[str] = None
    org_code: Optional[str] = None
    out_order_no: Optional[str] = None
    product_code: Optional[str] = None
    sales_product_code: Optional[str] = None
    scene: Optional[str] = None
    site: Optional[str] = None
    site_user_id: Optional[str] = None
    verify_id: Optional[str] = None
