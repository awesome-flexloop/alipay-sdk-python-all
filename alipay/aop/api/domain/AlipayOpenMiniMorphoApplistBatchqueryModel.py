#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MorphoIdentity import MorphoIdentity
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniMorphoApplistBatchqueryModel(AlipayModel):
    app_ids: Optional[str] = None
    identity: Optional[MorphoIdentity] = None
    keyword: Optional[str] = None
    online_state: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    status: Optional[str] = None
    type: Optional[str] = None
