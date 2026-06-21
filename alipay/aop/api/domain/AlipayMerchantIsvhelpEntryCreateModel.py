#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ExtInfoMap import ExtInfoMap
from alipay.aop.api.domain.MerchantEntryBeneficiaryInfo import MerchantEntryBeneficiaryInfo
from alipay.aop.api.domain.MerchantEntryLegalInfo import MerchantEntryLegalInfo
from alipay.aop.api.domain.MerchantEntryOrgInfo import MerchantEntryOrgInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantIsvhelpEntryCreateModel(AlipayModel):
    beneficiary_is_legal: Optional[str] = None
    ext_info: Optional[ExtInfoMap] = None
    external_id: Optional[str] = None
    merchant_entry_beneficiary_info: Optional[MerchantEntryBeneficiaryInfo] = None
    merchant_entry_legal_info: Optional[MerchantEntryLegalInfo] = None
    merchant_entry_org_info: Optional[MerchantEntryOrgInfo] = None
