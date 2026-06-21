#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QueryResult(AlipayModel):
    background_url: Optional[str] = None
    brand_id: Optional[str] = None
    brand_name: Optional[str] = None
    cc: Optional[str] = None
    company_id: Optional[str] = None
    company_name: Optional[str] = None
    engine: Optional[str] = None
    logo_url: Optional[str] = None
    model_id: Optional[str] = None
    model_name: Optional[str] = None
    prod_year: Optional[str] = None
    serie_group: Optional[str] = None
    serie_id: Optional[str] = None
    serie_name: Optional[str] = None
    serie_photo: Optional[str] = None
    style: Optional[str] = None
