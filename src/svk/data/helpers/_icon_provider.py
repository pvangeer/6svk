"""
Copyright (C) Stichting Deltares 2026. All rights reserved.

This file is part of the 6svk toolbox.

This program is free software; you can redistribute it and/or modify it under the terms of
the GNU Lesser General Public License as published by the Free Software Foundation; either
version 3 of the License, or (at your option) any later version.

This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY;
without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
See the GNU Lesser General Public License for more details.

You should have received a copy of the GNU Lesser General Public License along with this
program; if not, see <https://www.gnu.org/licenses/>.

All names, logos, and references to "Deltares" are registered trademarks of Stichting
Deltares and remain full property of Stichting Deltares at all times. All rights reserved.
"""
from svk.data._stormsurgebarrier import StormSurgeBarrier
from svk.data._icon import Icon, PathIconElement, RectIconElement, CircleIconElement, ClipPath
from svk.data._timeframe import TimeFrame
from svk.data._known_colors import KnownColors


class IconProvider:
    @staticmethod
    def create_icon(barrier: StormSurgeBarrier) -> Icon | None:
        match barrier:
            case StormSurgeBarrier.EasternScheldtBarrier:
                return IconProvider.create_eastern_scheldt_barrier_icon()
            case StormSurgeBarrier.HaringvlietBarrier:
                return IconProvider.create_haringvliet_sluices_icon()
            case StormSurgeBarrier.MaeslantBarrier:
                return IconProvider.create_maeslant_barrier_icon()
            case StormSurgeBarrier.HollandseIJsselBarrier:
                return IconProvider.create_hollandse_ijssel_barrier_icon()
            case StormSurgeBarrier.Ramspol:
                return IconProvider.create_ramspol_icon()
            case StormSurgeBarrier.HartelBarrier:
                return IconProvider.create_hartel_barrier_icon()
            case StormSurgeBarrier.All:
                return IconProvider.create_6svk_icon()
            case _:
                return None

    @staticmethod
    def create_rws_sluice_icon() -> Icon:
        return Icon(
            id="RwsSluice",
            elements=(
                RectIconElement(x=5.0033898, y=117.68813, width=10.840678, height=99.789833, stroke_linejoin="miter", stroke_width=10),
                RectIconElement(x=225.5966, y=117.68813, width=10.840678, height=99.789833, stroke_linejoin="miter", stroke_width=10),
                CircleIconElement(cx=104, cy=192, r=7, fill=KnownColors.Black),
                CircleIconElement(cx=139, cy=192, r=7, fill=KnownColors.Black),
                PathIconElement(d="m 123.13898,136.0339 -56.427116,35.30169 27.796611,55.03729", stroke_width=10),
                PathIconElement(d="m 151.35932,226.45084 25.85085,-55.59323 -53.36948,-34.74574 -0.42374,82.2", stroke_width=10),
                PathIconElement(d="m 75.61865,164.09659 v -36.42002 l 93.92879,-0.24776 -0.27955,36.66778", stroke_width=10),
                PathIconElement(d="M 88.949153,126.58305 V 94.616949 h 66.989827 l 0.27797,31.410171", stroke_width=10),
                RectIconElement(x=15.844068, y=9.2813559, width=11.39661, height=217.92543, stroke_linejoin="round", stroke_width=10),
                RectIconElement(x=216.02373, y=9.2813559, width=11.39661, height=217.92543, stroke_linejoin="round", stroke_width=10),
                PathIconElement(
                    d="m -7,225 c 11,-6 18,-6 29,0 10,6 18,6 29,0 10,-6 18,-6 29,0 10,6 18,6 29,0 10,-6 18,-6 29,0 10,6 18,6 29,0 10,-6 18,-6 29,0 10,6 18,6 29,0 10,-6 18,-6 29,0",
                    stroke_width=15,
                    stroke_linecap="round",
                    stroke=KnownColors.GreyAccent,
                ),
                RectIconElement(x=44.64407, y=31.349152, width=155.38306, height=34.189831, stroke_linejoin="miter", stroke_width=10),
                PathIconElement(
                    d="m -6.7220339,231.60339 c 11,-6 17.9999999,-6 28.9999999,0 10,6 18,6 29,0 10,-6 18,-6 29,0 10,6 18,6 28.999994,0 10,-6 18,-6 29,0 10,6 18,6 29,0 10,-6 18,-6 29,0 10,6 18,6 29,0 10,-6 18,-6 29,0",
                    stroke_width=13,
                    stroke_linecap="round",
                    stroke=KnownColors.Black,
                ),
                RectIconElement(x=4.7254238, y=0.27796611, width=231.54578, height=16.122034, stroke_linejoin="miter", stroke_width=10),
            ),
            clip_path=ClipPath(x=0, y=0, width=241, height=246),
            margin=20,
        )

    @staticmethod
    def create_maeslant_barrier_icon() -> Icon:
        return Icon(
            id=StormSurgeBarrier.MaeslantBarrier.name,
            elements=(
                PathIconElement(d="M 24.170359,196.3714 C 68.915299,121.29763 153.13367,157.57441 153.13367,157.57441"),
                PathIconElement(d="M 170.32004,147.49117 C 166.56264,51.164433 240.06307,35.859115 240.06307,35.859115"),
                PathIconElement(
                    d="m 46.695954,175.10982 59.056636,84.46477 15.10753,-104.03585 m 59.00465,-36.61713 100.94565,19.22777 -61.80346,-86.181516 m 13.76036,77.088746 -13.39074,-76.567648 m 32.22464,46.150649 -72.10403,19.914429",
                    stroke_width=10,
                ),
                PathIconElement(d="M 112.0344,218.59687 48.514185,177.73789 m 32.984057,45.65986 39.485568,-66.61042", stroke_width=10),
            ),
        )

    @staticmethod
    def create_hartel_barrier_icon() -> Icon:
        return Icon(
            id=StormSurgeBarrier.HartelBarrier.name,
            elements=(
                PathIconElement(
                    d="M 32.719705,119.49805 C 142.37679,26.445768 215.95329,38.323024 259.62374,39.121386 v 88.200944 c -68.85629,51.38753 -147.47737,63.81212 -228.32663,69.7072 z",
                    stroke_width=10,
                    fill=KnownColors.GreyAccent,
                ),
                PathIconElement(d="M 30.154808,260.33504 V 119.49805"),
                PathIconElement(d="M 258.25088,182.1445 V 41.307507"),
                PathIconElement(
                    d="m 32.008407,123.76584 c 0,0 75.339703,-3.11429 131.590113,-22.05024 77.1771,-25.980644 93.89133,-57.615128 93.89133,-57.615128"
                ),
                PathIconElement(
                    d="m 30.585812,118.78675 c 0,0 37.239771,-41.162762 108.828578,-62.594213 70.33467,-21.056 117.36416,-15.648555 117.36416,-15.648555"
                ),
                PathIconElement(
                    d="m 30.588689,194.58625 c 0,0 75.695341,-2.75864 131.945751,-21.69459 77.1771,-25.98065 95.47911,-47.86534 95.47911,-47.86534"
                ),
            ),
        )

    @staticmethod
    def create_ramspol_icon() -> Icon:
        return Icon(
            id=StormSurgeBarrier.Ramspol.name,
            elements=(
                PathIconElement(
                    d="m 108.51657,222.68539 c -35.403564,-269.85873 267.57095,-92.02657 31.28754,-0.0425", fill=KnownColors.GreyAccent
                ),
                PathIconElement(d="M 8.2382951,105.06773 116.74205,104.72071", stroke_width=10),
                PathIconElement(d="m 226.25716,166.70787 64.74651,0.1839", stroke_width=10),
            ),
        )

    @staticmethod
    def create_eastern_scheldt_barrier_icon() -> Icon:
        return Icon(
            id=StormSurgeBarrier.EasternScheldtBarrier.name,
            elements=(
                RectIconElement(
                    x=66.862007,
                    y=180.31404,
                    width=168.57761,
                    height=51.213451,
                    fill=KnownColors.GreyAccent,
                    stroke_width=10.0,
                ),
                RectIconElement(
                    x=34.976582,
                    y=120.26601,
                    width=46.28627,
                    height=148.67361,
                    stroke_width=10.0,
                ),
                RectIconElement(
                    x=220.18346,
                    y=120.26601,
                    width=46.28627,
                    height=148.67361,
                    stroke_width=10.0,
                ),
                PathIconElement(d="M 45.902124,121.32186 45.546474,56.949401", stroke_width=10.0),
                PathIconElement(d="M 71.974039,121.32186 71.618389,56.9494", stroke_width=10.0),
                PathIconElement(d="M 231.11045,121.32186 230.7548,56.949399", stroke_width=10.0),
                PathIconElement(d="M 257.52939,121.32186 257.17374,56.9494", stroke_width=10.0),
                PathIconElement(d="m 64.727389,161.1493 173.202481,-0.0806 v 0", fill=KnownColors.GreyAccent),
            ),
        )

    @staticmethod
    def create_hollandse_ijssel_barrier_icon() -> Icon:
        return Icon(
            id=StormSurgeBarrier.HollandseIJsselBarrier.name,
            elements=(
                PathIconElement(
                    d="M 44.405365,174.76525 196.62312,119.63966 196.97877,71.271404 42.982775,124.61875 Z",
                    stroke_width=10,
                    fill=KnownColors.GreyAccent,
                ),
                PathIconElement(d="M 40.062225,216.37618 V 75.539194"),
                PathIconElement(d="M 196.3172,174.10619 V 33.269194"),
                PathIconElement(
                    d="m 101.35995,235.79526 152.21776,-55.12559 0.35565,-48.36826 -153.996003,53.34735 z",
                    stroke_width=10,
                    fill=KnownColors.GreyAccent,
                ),
                PathIconElement(d="M 97.016813,277.40619 V 136.5692"),
                PathIconElement(d="M 253.27179,235.1362 V 94.299203"),
            ),
        )

    @staticmethod
    def create_6svk_icon() -> Icon:
        return Icon(
            id=StormSurgeBarrier.All.name,
            elements=tuple(
                [
                    PathIconElement(
                        d="m 25.873299,145.86588 q 4.685326,-5.58105 10.197474,-8.26822 5.512148,-2.68717 12.333431,-2.68717 6.545676,0 12.057824,2.48046 5.58105,2.41157 9.715161,6.95909 4.203013,4.47862 6.476774,10.61089 2.273762,6.13226 2.273762,12.81574 0,9.71516 -4.478621,17.63888 -4.409718,7.92371 -12.402333,12.40233 -7.923713,4.40972 -17.983383,4.40972 -11.575512,0 -19.981537,-5.64995 -8.406026,-5.64996 -12.884647,-16.67425 -4.4097182,-11.0932 -4.4097182,-27.07843 0,-13.02245 2.6871722,-23.28883 2.687172,-10.26637 7.717007,-17.01875 5.029836,-6.75239 12.195628,-10.19748 7.165793,-3.445091 16.329739,-3.445091 8.819437,0 15.502917,3.445091 6.752381,3.44509 10.128572,8.54383 3.445092,5.09874 3.445092,9.78406 0,2.82498 -2.135957,5.16764 -2.135957,2.27376 -5.443246,2.27376 -2.893878,0 -5.374345,-1.79144 -2.480466,-1.86035 -3.651798,-5.09874 -1.584742,-4.13411 -5.029835,-6.61458 -3.445093,-2.54937 -7.992615,-2.54937 -3.651798,0 -7.303596,2.13596 -3.582896,2.06706 -6.063363,5.64995 -5.029835,7.3036 -5.925559,26.0449 z m 18.6035,42.78805 q 6.959087,0 11.506609,-5.64995 4.547522,-5.71885 4.547522,-14.9517 0,-6.27007 -2.135957,-10.74869 -2.135958,-4.54752 -5.856658,-6.89019 -3.7207,-2.41156 -8.19932,-2.41156 -4.271915,0 -8.19932,2.27376 -3.858504,2.27376 -6.270069,6.61458 -2.342663,4.27191 -2.342663,10.05967 0,9.30175 4.82313,15.50292 4.823129,6.20116 12.126726,6.20116 z M 145.48693,170.18824 q 0,9.16394 -4.75423,16.46754 -4.68533,7.30359 -13.78037,11.43771 -9.09505,4.13411 -21.56628,4.13411 -14.951703,0 -24.666864,-5.64995 -6.890185,-4.06521 -11.231002,-10.8176 -4.271914,-6.82128 -4.271914,-13.22915 0,-3.7207 2.549368,-6.33897 2.61827,-2.68717 6.614578,-2.68717 3.238387,0 5.443246,2.06705 2.273761,2.06706 3.858504,6.13227 1.929252,4.82313 4.134111,8.06151 2.273761,3.23839 6.33897,5.37435 4.06521,2.06705 10.679783,2.06705 9.09505,0 14.745,-4.20301 5.71885,-4.27191 5.71885,-10.61088 0,-5.02984 -3.10058,-8.13042 -3.03168,-3.16949 -7.92371,-4.82313 -4.82313,-1.65365 -12.95355,-3.514 -10.886493,-2.54937 -18.258991,-5.92556 -7.303596,-3.44509 -11.644413,-9.30175 -4.271915,-5.92556 -4.271915,-14.67609 0,-8.33713 4.547523,-14.8139 4.547522,-6.47677 13.160253,-9.92187 8.612732,-3.51399 20.257143,-3.51399 9.30175,0 16.05413,2.34266 6.82129,2.27376 11.29991,6.13227 4.47862,3.7896 6.54567,7.99261 2.06706,4.20302 2.06706,8.19932 0,3.6518 -2.61827,6.61458 -2.54937,2.89388 -6.40787,2.89388 -3.514,0 -5.37435,-1.72255 -1.79145,-1.79145 -3.9274,-5.78775 -2.75608,-5.71886 -6.61458,-8.88834 -3.85851,-3.23839 -12.40234,-3.23839 -7.923708,0 -12.81574,3.51399 -4.823129,3.4451 -4.823129,8.33713 0,3.03168 1.653644,5.23654 1.653645,2.20486 4.547522,3.7896 2.893878,1.58474 5.856658,2.48047 2.962775,0.89572 9.784065,2.61827 8.54383,1.99815 15.43401,4.40972 6.95909,2.41156 11.78222,5.85665 4.89203,3.4451 7.5792,8.75054 2.75608,5.23654 2.75608,12.88465 z m 5.85666,-58.97999 22.87542,67.73052 22.94432,-68.21283 q 1.79144,-5.37435 2.68717,-7.4414 0.89572,-2.13596 2.96278,-3.789604 2.06705,-1.722546 5.64995,-1.722546 2.61827,0 4.82313,1.309135 2.27376,1.309135 3.51399,3.513995 1.30914,2.13596 1.30914,4.34082 0,1.51584 -0.41341,3.30728 -0.41341,1.72255 -1.03353,3.4451 -0.62012,1.65364 -1.24023,3.44509 l -24.46016,66.00797 q -1.30914,3.78961 -2.61827,7.2347 -1.30914,3.37619 -3.03168,5.99446 -1.72255,2.54937 -4.61643,4.20301 -2.82497,1.65365 -6.95908,1.65365 -4.13411,0 -7.02799,-1.65365 -2.82498,-1.58474 -4.61643,-4.20301 -1.72254,-2.68717 -3.03168,-6.06336 -1.30913,-3.37619 -2.61827,-7.1658 l -24.04674,-65.45676 q -0.62012,-1.79144 -1.30914,-3.51399 -0.62012,-1.72255 -1.10243,-3.7207 -0.41341,-1.99815 -0.41341,-3.37619 0,-3.51399 2.82498,-6.40787 2.82497,-2.89388 7.09689,-2.89388 5.23654,0 7.37249,3.23839 2.20486,3.16948 4.47862,10.19747 z m 76.27436,-1.03353 v 35.41555 l 40.16978,-41.89232 q 2.89388,-3.03168 4.89203,-4.478621 2.06706,-1.446939 5.44325,-1.446939 4.40972,0 7.09689,2.61827 2.75607,2.54937 2.75607,6.27007 0,4.47862 -4.61642,8.88834 l -24.87357,23.56443 28.66317,41.0655 q 3.03168,4.27192 4.54752,7.51031 1.51584,3.16948 1.51584,6.20116 0,3.37619 -2.68717,5.85666 -2.61827,2.48047 -7.16579,2.48047 -4.27192,0 -6.95909,-1.79145 -2.68717,-1.86035 -4.54752,-4.89203 -1.86035,-3.03168 -3.30729,-5.51215 l -24.18455,-37.207 -16.74315,16.05413 v 20.87726 q 0,6.33897 -2.89388,9.43956 -2.89387,3.03168 -7.4414,3.03168 -2.61827,0 -5.02983,-1.37804 -2.41157,-1.37804 -3.7207,-3.7207 -0.96463,-1.92925 -1.17133,-4.47862 -0.20671,-2.54937 -0.20671,-7.3725 v -75.10302 q 0,-6.20116 2.68717,-9.30175 2.75608,-3.10058 7.4414,-3.10058 4.61643,0 7.4414,3.10058 2.89388,3.03168 2.89388,9.30175 z",
                        stroke_width=0,
                        fill=KnownColors.Black,
                    )
                ]
            ),
        )

    @staticmethod
    def create_sluice_panheel_icon() -> Icon:
        return Icon(
            id="SluicePanheel",
            elements=(
                PathIconElement(
                    d="m 100.96279,14.957051 c 38.18384,36.720631 21.52963,46.708333 42.27413,64.100509 17.33351,14.532393 69.26412,64.1233 87.26681,78.47597 21.87696,17.44143 40.15819,18.93845 56.94203,33.1776"
                ),
                PathIconElement(
                    d="m 202.55042,284.59737 c -5.96657,-7.3598 -11.52272,-11.66486 -19.269,-20.31014 -26.97175,-12.55583 -34.32989,-17.4526 -44.97993,-28.56898 5.59365,-6.64934 17.58232,-14.19349 12.36092,-19.34162 C 134.55543,200.49564 86.89194,155.68685 69.2326,139.27407 54.360657,134.48385 45.695466,130.95813 37.012065,127.91428 30.013233,121.65316 23.447581,112.87682 11.947218,101.28953"
                ),
                PathIconElement(
                    d="m 55.623121,75.880925 c 12.459902,10.857716 28.280115,27.062905 28.280115,27.062905 l 2.964971,21.69317 81.031213,71.41732 29.52833,2.06013 c 0,0 35.62137,28.18535 54.59306,42.91907 C 274.42032,258.42934 219.87316,184.52591 205.32486,172.363 174.46481,146.56288 130.84074,105.2633 114.67977,92.705201 105.80174,85.806409 10.676736,36.714079 55.623121,75.880925 Z",
                    stroke_width=15,
                    fill=KnownColors.GreyAccent,
                ),
                PathIconElement(
                    d="m 141.80463,136.65433 c 33.34311,29.43249 13.04739,46.00925 13.04739,46.00925 -26.0331,-21.30902 -39.95993,-34.38747 -59.056645,-51.50289 0,0 18.467815,-18.81761 46.009255,5.49364 z",
                    stroke_width=10,
                    fill=KnownColors.White,
                ),
                PathIconElement(
                    d="m 89.575392,201.7873 c -34.02982,-27.37237 -12.360689,-46.35261 -12.360689,-46.35261 26.033107,21.30902 38.243177,34.38748 57.339887,51.5029 0,0 -16.35387,17.87489 -44.979198,-5.15029 z",
                    stroke_width=10,
                    fill=KnownColors.White,
                ),
                PathIconElement(
                    d="m 197.42774,163.09249 17.16763,-1.03006 1.03006,-16.13758", stroke_width=10, stroke=KnownColors.GreyAccent
                ),
                PathIconElement(
                    d="m 117.04189,90.220097 17.16763,-1.03006 1.03006,-16.13758", stroke_width=10, stroke=KnownColors.GreyAccent
                ),
                PathIconElement(
                    d="m 68.899876,141.78761 17.16763,-1.03006 1.03006,-16.13758", stroke_width=10, stroke=KnownColors.GreyAccent
                ),
                PathIconElement(
                    d="m 144.30821,210.49849 17.16763,-1.03006 1.03006,-16.13758", stroke_width=10, stroke=KnownColors.GreyAccent
                ),
            ),
        )

    @staticmethod
    def create_haringvliet_sluices_icon() -> Icon:
        return Icon(
            id=StormSurgeBarrier.HaringvlietBarrier.name,
            elements=(
                PathIconElement(d="M 51.638567,218.00261 C 18.139966,185.89907 19.91285,142.81025 19.91285,142.81025"),
                PathIconElement(d="m 283.62638,163.97208 c -6.25032,42.98142 -16.43842,55.23733 -16.43842,55.23733"),
                PathIconElement(
                    d="m 49.442776,208.75838 76.910984,-71.41731 -98.885556,17.16761 m 251.625456,16.60254 -113.30637,-31.24507 101.63238,75.1942 M 207.69651,110.29944 84.432913,109.95609 M 274.89266,233.67007 37.635997,232.98337",
                    stroke_width=10,
                ),
                PathIconElement(
                    d="m 45.322541,84.464738 -29.249338,-50.06664 -29.24934,-50.066643 57.983651,-0.29735 57.983656,-0.29735 -28.734314,50.36399 z",
                    stroke_width=10,
                    fill=KnownColors.GreyAccent,
                    transform="matrix(0.75456845,0,0,0.56407441,110.91278,121.99129)",
                ),
            ),
        )

    @staticmethod
    def create_time_frame_now_icon() -> Icon:
        return Icon(
            id=TimeFrame.Now.name,
            elements=tuple(
                [
                    PathIconElement(
                        d="m 52.550102,189.38019 153.669208,-0.19083 0.1952,72.93908 m 47.44872,-40.78067 -46.99687,40.47311 m -45.43164,-40.73769 44.67828,41.15982"
                    )
                ]
            ),
        )

    @staticmethod
    def create_time_frame_near_future_icon() -> Icon:
        return Icon(
            id=TimeFrame.NearFuture.name,
            elements=tuple(
                [
                    PathIconElement(
                        d="m 58.082886,173.69718 179.530904,0.30091 m -40.78067,-47.44872 40.47311,46.99687 m -40.73769,45.43164 41.15982,-44.67828"
                    )
                ]
            ),
        )

    @staticmethod
    def create_time_frame_future_icon() -> Icon:
        return Icon(
            id=TimeFrame.Future.name,
            elements=tuple(
                [
                    PathIconElement(
                        d="M 34.048204,170.95036 C 95.440663,82.251406 178.95804,105.79218 237.61379,173.99809 m 0.42164,-42.29843 -0.7292,41.84658 m -44.17122,0.45245 44.59335,0.30091"
                    ),
                    PathIconElement(d="M 67.960734,174 H 85.128362", stroke_width=10, stroke=KnownColors.GreyAccent),
                    PathIconElement(d="m 112.3865,174 h 17.16763", stroke_width=10, stroke=KnownColors.GreyAccent),
                    PathIconElement(d="m 154.78043,174 h 17.16763", stroke_width=10, stroke=KnownColors.GreyAccent),
                ]
            ),
        )

    @staticmethod
    def create_time_frame_icon(time_frame: TimeFrame) -> Icon | None:
        match time_frame:
            case TimeFrame.Now:
                return IconProvider.create_time_frame_now_icon()
            case TimeFrame.NearFuture:
                return IconProvider.create_time_frame_near_future_icon()
            case TimeFrame.Future:
                return IconProvider.create_time_frame_future_icon()

        return None
