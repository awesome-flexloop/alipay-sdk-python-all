#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ZMGOBasicConfig import ZMGOBasicConfig
from alipay.aop.api.domain.ZMGOExtConfig import ZMGOExtConfig
from alipay.aop.api.domain.ZMGOObligationConfig import ZMGOObligationConfig
from alipay.aop.api.domain.ZMGOOpenConfig import ZMGOOpenConfig
from alipay.aop.api.domain.ZMGOQuitConfig import ZMGOQuitConfig
from alipay.aop.api.domain.ZMGORightConfig import ZMGORightConfig
from alipay.aop.api.domain.ZMGOSettlementConfig import ZMGOSettlementConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaMerchantZmgoTemplateCreateModel(AlipayModel):
    basic_config: Optional[ZMGOBasicConfig] = None
    ext_config: Optional[ZMGOExtConfig] = None
    obligation_config: Optional[ZMGOObligationConfig] = None
    open_config: Optional[ZMGOOpenConfig] = None
    quit_config: Optional[ZMGOQuitConfig] = None
    right_config: Optional[ZMGORightConfig] = None
    settlement_config: Optional[ZMGOSettlementConfig] = None
