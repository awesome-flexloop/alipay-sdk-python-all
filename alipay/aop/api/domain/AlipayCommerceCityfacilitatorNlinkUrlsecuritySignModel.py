#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceCityfacilitatorNlinkUrlsecuritySignModel(AlipayModel):
    item_id: Optional[str] = None
    se_uuid: Optional[str] = None
    sn: Optional[str] = None
    supplier_id: Optional[str] = None
    tag_id: Optional[str] = None
