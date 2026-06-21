#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiPcbenefitcoreBfactivitfacadeQueryModel(AlipayModel):
    partner_id: Optional[str] = None
    product_ids: Optional[str] = None
    request_from: Optional[str] = None
    status: Optional[str] = None
    user_id: Optional[str] = None
