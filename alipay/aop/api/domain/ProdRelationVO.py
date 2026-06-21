#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ProdRelationVO(AlipayModel):
    num: Optional[str] = None
    num_type: Optional[str] = None
    prod_code: Optional[str] = None
    prod_rel_code: Optional[str] = None
    prod_rel_name: Optional[str] = None
    prod_rel_type: Optional[str] = None
    prod_rel_version: Optional[str] = None
    prod_version: Optional[str] = None
    sub_prod_rel_type: Optional[str] = None
