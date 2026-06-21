#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SelectedSealPosition import SelectedSealPosition
from alipay.aop.api.domain.SignedCrossResult import SignedCrossResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntlescenterFileDTO(AlipayModel):
    file_date: Optional[str] = None
    file_hash: Optional[str] = None
    file_id: Optional[str] = None
    file_key: Optional[str] = None
    file_md_5: Optional[str] = None
    file_name: Optional[str] = None
    file_pages: Optional[str] = None
    file_size: Optional[str] = None
    file_url: Optional[str] = None
    selected_seal_position_list: Optional[List[SelectedSealPosition]] = None
    signed_cross_results: Optional[List[SignedCrossResult]] = None
