#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalLeadproducttypeQueryModel(AlipayModel):
    bid: Optional[str] = None
    end_time: Optional[str] = None
    ep_name: Optional[str] = None
    request_source: Optional[str] = None
    start_time: Optional[str] = None
