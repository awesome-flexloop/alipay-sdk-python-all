#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PayForPrivilegeCardTemplateConfig import PayForPrivilegeCardTemplateConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantPayforprivilegeProfileSetModel(AlipayModel):
    card_template_config: Optional[PayForPrivilegeCardTemplateConfig] = None
