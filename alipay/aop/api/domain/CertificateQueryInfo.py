#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CertificateInstanceAmountInfo import CertificateInstanceAmountInfo
from alipay.aop.api.domain.CertificateSkuInfo import CertificateSkuInfo
from alipay.aop.api.domain.CertificateTimesCardInfo import CertificateTimesCardInfo
from alipay.aop.api.domain.CertificateUseRuleInfo import CertificateUseRuleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CertificateQueryInfo(AlipayModel):
    amount_info: Optional[CertificateInstanceAmountInfo] = None
    can_use: Optional[str] = None
    certificate_id: Optional[str] = None
    code: Optional[str] = None
    out_order_id: Optional[str] = None
    sku_info: Optional[CertificateSkuInfo] = None
    status: Optional[str] = None
    times_card_info: Optional[CertificateTimesCardInfo] = None
    use_rule_info: Optional[CertificateUseRuleInfo] = None
    valid_begin_time: Optional[str] = None
    valid_end_time: Optional[str] = None
