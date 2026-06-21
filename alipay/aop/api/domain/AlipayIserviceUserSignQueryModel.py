#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceUserSignQueryModel(AlipayModel):
    agreement_gmt_create_end: Optional[str] = None
    agreement_gmt_create_start: Optional[str] = None
    current_page: Optional[str] = None
    id_card: Optional[str] = None
    page_size: Optional[str] = None
