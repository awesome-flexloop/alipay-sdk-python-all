#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AftersaleAddressInfoDTO import AftersaleAddressInfoDTO
from alipay.aop.api.domain.AftersaleItemInfoDTO import AftersaleItemInfoDTO
from alipay.aop.api.domain.CertificateInfoDTO import CertificateInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniOrderAftersaleCreateModel(AlipayModel):
    aftersale_reason_code: Optional[str] = None
    certificate_infos: Optional[List[CertificateInfoDTO]] = None
    item_infos: Optional[List[AftersaleItemInfoDTO]] = None
    merchant_address_info: Optional[AftersaleAddressInfoDTO] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    out_aftersale_id: Optional[str] = None
    out_order_id: Optional[str] = None
    path: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_reason: Optional[str] = None
    type: Optional[str] = None
    user_id: Optional[str] = None
