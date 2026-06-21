#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OpenApiAppleRequestHeader import OpenApiAppleRequestHeader
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserApplepayMerchantauthtokenGetModel(AlipayModel):
    amount: Optional[str] = None
    currency_code: Optional[str] = None
    partner_owned_merchant_identifier: Optional[str] = None
    provisioning_bundle_identifier: Optional[str] = None
    request_header: Optional[OpenApiAppleRequestHeader] = None
    transaction_notification_identifier: Optional[str] = None
