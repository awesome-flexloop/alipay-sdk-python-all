#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AgreementQuotaModifyList import AgreementQuotaModifyList
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundAgreementQuotaModifyModel(AlipayModel):
    agreement_quota_modify_list: Optional[List[AgreementQuotaModifyList]] = None
    biz_scene: Optional[str] = None
    product_code: Optional[str] = None
