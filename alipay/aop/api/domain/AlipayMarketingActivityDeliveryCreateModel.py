#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DeliveryAgencyMerchantInfo import DeliveryAgencyMerchantInfo
from alipay.aop.api.domain.DeliveryBaseInfo import DeliveryBaseInfo
from alipay.aop.api.domain.DeliveryConfig import DeliveryConfig
from alipay.aop.api.domain.DeliveryPlayConfig import DeliveryPlayConfig
from alipay.aop.api.domain.DeliveryTargetRule import DeliveryTargetRule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingActivityDeliveryCreateModel(AlipayModel):
    belong_merchant_info: Optional[DeliveryAgencyMerchantInfo] = None
    delivery_base_info: Optional[DeliveryBaseInfo] = None
    delivery_booth_code: Optional[str] = None
    delivery_config_list: Optional[List[DeliveryConfig]] = None
    delivery_play_config: Optional[DeliveryPlayConfig] = None
    delivery_target_rule: Optional[DeliveryTargetRule] = None
    idem_no: Optional[str] = None
    merchant_access_mode: Optional[str] = None
    out_biz_no: Optional[str] = None
