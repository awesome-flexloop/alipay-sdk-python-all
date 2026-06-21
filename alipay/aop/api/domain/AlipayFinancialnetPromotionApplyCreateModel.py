#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SignInfo import SignInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFinancialnetPromotionApplyCreateModel(AlipayModel):
    apply_open_id: Optional[str] = None
    apply_template_info: Optional[str] = None
    apply_user_id: Optional[str] = None
    asset_inst_id: Optional[str] = None
    asset_resource_id: Optional[str] = None
    entry_app_id: Optional[str] = None
    finance_inst_iprole_id: Optional[str] = None
    fund_inst_id: Optional[str] = None
    org_code: Optional[str] = None
    out_biz_no: Optional[str] = None
    product_code: Optional[str] = None
    promote_open_id: Optional[str] = None
    promote_user_id: Optional[str] = None
    sign_info: Optional[SignInfo] = None
