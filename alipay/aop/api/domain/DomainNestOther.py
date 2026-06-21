#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RegressionInDomian import RegressionInDomian
from alipay.aop.api.domain.RegressionPrivate import RegressionPrivate
from alipay.aop.api.domain.RegressionPublic import RegressionPublic
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DomainNestOther(AlipayModel):
    com_domain: Optional[RegressionInDomian] = None
    com_private: Optional[RegressionPrivate] = None
    com_public: Optional[RegressionPublic] = None
