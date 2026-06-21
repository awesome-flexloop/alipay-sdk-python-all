#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.NDeliveryBaseInfo import NDeliveryBaseInfo
from alipay.aop.api.domain.NDeliveryPalyConfig import NDeliveryPalyConfig
from alipay.aop.api.domain.NDeliveryTargetRule import NDeliveryTargetRule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationIotnspoperationDeliveryCreateModel(AlipayModel):
    merchant_access_mode: Optional[str] = None
    n_delivery_base_info: Optional[NDeliveryBaseInfo] = None
    n_delivery_paly_config: Optional[NDeliveryPalyConfig] = None
    n_delivery_target_rule: Optional[NDeliveryTargetRule] = None
    out_biz_no: Optional[str] = None
