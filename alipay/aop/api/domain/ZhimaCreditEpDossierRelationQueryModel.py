#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpDossierRelationQueryModel(AlipayModel):
    ep_cert_no: Optional[str] = None
    product_code: Optional[str] = None
    relation_code_list: Optional[str] = None
