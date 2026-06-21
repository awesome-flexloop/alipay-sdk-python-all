#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BizOpenCertificateInfoForEntry import BizOpenCertificateInfoForEntry
from alipay.aop.api.domain.BizOpenCommonMerchantLicenseInfo import BizOpenCommonMerchantLicenseInfo
from alipay.aop.api.domain.SettleBankCardInfo import SettleBankCardInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpInteopSettleCreateModel(AlipayModel):
    bank_card_info: Optional[SettleBankCardInfo] = None
    benefit_info: Optional[BizOpenCertificateInfoForEntry] = None
    benefit_infos: Optional[List[BizOpenCertificateInfoForEntry]] = None
    inteop_order_no: Optional[str] = None
    legal_info: Optional[BizOpenCertificateInfoForEntry] = None
    license_info: Optional[BizOpenCommonMerchantLicenseInfo] = None
    merchant_type: Optional[str] = None
    operator_login_id: Optional[str] = None
