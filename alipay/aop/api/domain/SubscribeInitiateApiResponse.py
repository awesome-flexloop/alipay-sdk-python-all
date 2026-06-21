#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SubscriptionPackageDetailDTO import SubscriptionPackageDetailDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubscribeInitiateApiResponse(AlipayModel):
    qr_code_image_url: Optional[str] = None
    subscribe_token: Optional[str] = None
    subscribe_url: Optional[str] = None
    subscription_packages: Optional[SubscriptionPackageDetailDTO] = None
