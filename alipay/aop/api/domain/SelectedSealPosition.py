#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SelectedSealPosition(AlipayModel):
    location_type: Optional[str] = None
    main_body_page: Optional[str] = None
    pos_x: Optional[str] = None
    pos_y: Optional[str] = None
    position_type: Optional[str] = None
    seal_height: Optional[str] = None
    seal_width: Optional[str] = None
