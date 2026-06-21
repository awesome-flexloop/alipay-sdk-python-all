#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RecycleDeliveryVO import RecycleDeliveryVO
from alipay.aop.api.domain.RecycleStdOrderBaseVO import RecycleStdOrderBaseVO
from alipay.aop.api.domain.RecycleStdOrderFundSubSidyVO import RecycleStdOrderFundSubSidyVO
from alipay.aop.api.domain.RecycleStdOrderMerchantInfoVO import RecycleStdOrderMerchantInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleStdOrderAllVO(AlipayModel):
    order_base: Optional[RecycleStdOrderBaseVO] = None
    order_delivery: Optional[RecycleDeliveryVO] = None
    order_fund_subsidy: Optional[RecycleStdOrderFundSubSidyVO] = None
    order_merchant: Optional[RecycleStdOrderMerchantInfoVO] = None
    order_sendback: Optional[RecycleDeliveryVO] = None
