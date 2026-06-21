#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObccontractCreateModel(AlipayModel):
    contract_no: Optional[str] = None
    event_type: Optional[str] = None
    file_id: Optional[str] = None
