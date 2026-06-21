#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BaseInfo import BaseInfo
from alipay.aop.api.domain.BusinessLicenceInfo import BusinessLicenceInfo
from alipay.aop.api.domain.OperatorInfo import OperatorInfo
from alipay.aop.api.domain.PersonnalBankAccountInfo import PersonnalBankAccountInfo
from alipay.aop.api.domain.ShopInfo import ShopInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandPersonalApplyModel(AlipayModel):
    base_info: Optional[BaseInfo] = None
    business_license_info: Optional[BusinessLicenceInfo] = None
    login_id: Optional[str] = None
    operator_info: Optional[OperatorInfo] = None
    out_biz_no: Optional[str] = None
    personal_bank_account_info: Optional[PersonnalBankAccountInfo] = None
    shop_info: Optional[ShopInfo] = None
