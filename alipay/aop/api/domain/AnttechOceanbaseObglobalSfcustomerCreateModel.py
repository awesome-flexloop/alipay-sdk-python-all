#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalSfcustomerCreateModel(AlipayModel):
    bd: Optional[str] = None
    cid: Optional[str] = None
    country: Optional[str] = None
    creator: Optional[str] = None
    customer_industry: Optional[str] = None
    customer_short_name: Optional[str] = None
    ep_cert_no: Optional[str] = None
    ep_name: Optional[str] = None
    region: Optional[str] = None
    salesforce_region: Optional[str] = None
