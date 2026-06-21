#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DesignTextInfo import DesignTextInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemDesignTextInfo(AlipayModel):
    design_text_info_list: Optional[List[DesignTextInfo]] = None
    item_id: Optional[str] = None
