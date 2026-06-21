#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MiniCertificateUseInfo import MiniCertificateUseInfo
from alipay.aop.api.domain.MiniItemInfo import MiniItemInfo
from alipay.aop.api.domain.MiniPriceInfoDTO import MiniPriceInfoDTO
from alipay.aop.api.domain.MiniRefundInfo import MiniRefundInfo
from alipay.aop.api.domain.MiniStatusInfo import MiniStatusInfo
from alipay.aop.api.domain.MiniUserInfo import MiniUserInfo
from alipay.aop.api.domain.OrderBaseInfo import OrderBaseInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CertificateUseInfoDTO(AlipayModel):
    certificate_use_info: Optional[MiniCertificateUseInfo] = None
    item_info: Optional[MiniItemInfo] = None
    order_base_info: Optional[OrderBaseInfo] = None
    price_info: Optional[MiniPriceInfoDTO] = None
    refund_info: Optional[MiniRefundInfo] = None
    status_info: Optional[MiniStatusInfo] = None
    user_info: Optional[MiniUserInfo] = None
