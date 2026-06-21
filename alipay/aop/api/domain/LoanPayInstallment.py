#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LoanPayInstallment(AlipayModel):
    base_element: Optional[str] = None
    details_element: Optional[str] = None
    extends_element: Optional[str] = None
    installment_id: Optional[str] = None
