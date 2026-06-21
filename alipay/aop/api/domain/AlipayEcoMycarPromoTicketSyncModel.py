#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CodeNOList import CodeNOList
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarPromoTicketSyncModel(AlipayModel):
    active_id: Optional[str] = None
    code_no_list: Optional[List[CodeNOList]] = None
    source_type: Optional[str] = None
