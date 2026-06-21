#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LocalAppxCategoryVO import LocalAppxCategoryVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LocalCategoryAndParentVO(AlipayModel):
    cat_and_parent: Optional[List[LocalAppxCategoryVO]] = None
