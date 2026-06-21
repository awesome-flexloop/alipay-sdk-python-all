#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CertificateUseRuleInfo(AlipayModel):
    use_limit: Optional[str] = None
    use_num_limit: Optional[str] = None
