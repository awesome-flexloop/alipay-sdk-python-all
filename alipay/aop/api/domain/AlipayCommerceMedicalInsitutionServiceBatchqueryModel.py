#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalInsitutionServiceBatchqueryModel(AlipayModel):
    end_date: Optional[str] = None
    indicator_type: Optional[str] = None
    org_id: Optional[str] = None
    start_date: Optional[str] = None
