#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseUserorgandroleBatchqueryModel(AlipayModel):
    end_time: Optional[str] = None
    passport_id_list: Optional[str] = None
    start_time: Optional[str] = None
