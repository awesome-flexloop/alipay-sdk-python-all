#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsuranceClauseInfo(AlipayModel):
    additional_item: Optional[str] = None
    main_item_code: Optional[str] = None
    main_item_content: Optional[str] = None
    special: Optional[str] = None
