#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BaseInfo import BaseInfo
from alipay.aop.api.domain.BusinessBankAccountInfo import BusinessBankAccountInfo
from alipay.aop.api.domain.BusinessLicenceInfo import BusinessLicenceInfo
from alipay.aop.api.domain.LegalRepresentativeInfo import LegalRepresentativeInfo
from alipay.aop.api.domain.ShopInfo import ShopInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandEnterpriseApplyModel(AlipayModel):
    base_info: Optional[BaseInfo] = None
    business_bank_account_info: Optional[BusinessBankAccountInfo] = None
    business_license_info: Optional[BusinessLicenceInfo] = None
    legal_representative_info: Optional[LegalRepresentativeInfo] = None
    login_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    shop_info: Optional[ShopInfo] = None
