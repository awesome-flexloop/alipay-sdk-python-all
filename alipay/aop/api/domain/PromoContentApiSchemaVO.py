#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PromoContentApiSchemaVO(AlipayModel):
    demo_pic: Optional[str] = None
    schema_id: Optional[str] = None
    schema_xml: Optional[str] = None
